"""BITFA base metric scoring"""
from typing import Optional, List, Tuple


def calculate_score_from_metrics(
    *,
    liquidity: float,
    volume_24h: float,
    market_cap: float,
    price_change_24h: Optional[float],
    price_change_1h: Optional[float],
    buys: float,
    sells: float,
    age_h: Optional[float],
    has_rank: bool,
    rank: Optional[int],
) -> Tuple[int, List[str], List[str], str, int]:
    score = 0
    reasons = []
    warnings = []
    confidence = 40
    risk_base = "متوسط"

    if liquidity > 0:
        confidence += 12
    if volume_24h > 0:
        confidence += 10
    if market_cap > 0:
        confidence += 10
    if price_change_24h is not None:
        confidence += 8
    if has_rank:
        confidence += 12
    if age_h is not None:
        confidence += 8
    confidence = min(100, confidence)

    if liquidity >= 400000:
        score += 22
        reasons.append(f"لیکوئیدیتی عالی: ${liquidity:,.0f}")
    elif liquidity >= 150000:
        score += 17
        reasons.append(f"لیکوئیدیتی خوب: ${liquidity:,.0f}")
    elif liquidity >= 50000:
        score += 12
        reasons.append(f"لیکوئیدیتی قابل قبول: ${liquidity:,.0f}")
    elif liquidity >= 15000:
        score += 6
        reasons.append(f"لیکوئیدیتی متوسط: ${liquidity:,.0f}")
        warnings.append("لغزش متوسط ممکن است")
    elif liquidity >= 5000:
        score += 2
        reasons.append(f"لیکوئیدیتی کم: ${liquidity:,.0f}")
        warnings.append("لغزش بالا")
    elif liquidity > 0:
        reasons.append(f"لیکوئیدیتی خیلی کم: ${liquidity:,.0f}")
        warnings.append("ریسک نقدشوندگی")
        score -= 5
    else:
        reasons.append("لیکوئیدیتی دکس نامشخص (ممکن است بیشتر CEX باشد)")

    if volume_24h >= 800000:
        score += 16
        reasons.append(f"حجم بسیار بالا: ${volume_24h:,.0f}")
    elif volume_24h >= 200000:
        score += 12
        reasons.append(f"حجم خوب: ${volume_24h:,.0f}")
    elif volume_24h >= 60000:
        score += 8
        reasons.append(f"حجم متوسط رو به بالا: ${volume_24h:,.0f}")
    elif volume_24h >= 20000:
        score += 4
        reasons.append(f"حجم متوسط: ${volume_24h:,.0f}")
    elif volume_24h > 0:
        score += 1
        reasons.append(f"حجم کم: ${volume_24h:,.0f}")
    else:
        reasons.append("حجم دکس کم/نامشخص")

    if liquidity > 0 and volume_24h > 0:
        vol_liq = volume_24h / liquidity
        if vol_liq >= 2.0:
            score += 5
            reasons.append("نسبت حجم/لیکوئیدیتی قوی")
        elif vol_liq >= 0.7:
            score += 2
        elif vol_liq < 0.12:
            score -= 8
            warnings.append("حجم نسبت به لیکوئیدیتی ضعیف")

    if rank and rank <= 300:
        score += 14
        reasons.append(f"رتبه مارکت‌کپ خوب: #{rank}")
        risk_base = "کم تا متوسط"
    elif rank and rank <= 800:
        score += 11
        reasons.append(f"رتبه مارکت‌کپ متوسط: #{rank}")
        risk_base = "متوسط"
    elif rank and rank <= 2000:
        score += 8
        reasons.append(f"رتبه مارکت‌کپ: #{rank}")
        risk_base = "متوسط تا بالا"
    elif 0 < market_cap < 2_500_000:
        score += 10
        reasons.append(f"مارکت‌کپ خیلی کم: ${market_cap:,.0f}")
        risk_base = "بالا"
    elif 2_500_000 <= market_cap < 25_000_000:
        score += 15
        reasons.append(f"مارکت‌کپ مناسب (کم‌کپ): ${market_cap:,.0f}")
        risk_base = "متوسط تا بالا"
    elif 25_000_000 <= market_cap < 150_000_000:
        score += 12
        reasons.append(f"مارکت‌کپ متوسط: ${market_cap:,.0f}")
        risk_base = "متوسط"
    elif market_cap >= 150_000_000:
        score += 7
        reasons.append(f"مارکت‌کپ نسبتاً بالا: ${market_cap:,.0f}")
        risk_base = "کم تا متوسط"
    else:
        reasons.append("مارکت‌کپ نامشخص")

    if price_change_24h is None:
        reasons.append("تغییر ۲۴س نامشخص")
        score += 3
    elif 8 <= price_change_24h <= 55:
        score += 14
        reasons.append(f"رشد ۲۴س معقول: {price_change_24h:.1f}%")
    elif 55 < price_change_24h <= 120:
        score += 9
        reasons.append(f"رشد ۲۴س قوی: {price_change_24h:.1f}%")
        warnings.append("رشد زیاد → احتمال پولبک")
    elif price_change_24h > 120:
        score += 3
        reasons.append(f"رشد بسیار زیاد: {price_change_24h:.1f}%")
        warnings.append("احتمال FOMO")
    elif 0 <= price_change_24h < 8:
        score += 7
        reasons.append(f"نوسان ملایم: {price_change_24h:.1f}%")
    elif -15 <= price_change_24h < 0:
        score += 4
        reasons.append(f"اصلاح خفیف: {price_change_24h:.1f}%")
    else:
        reasons.append(f"ریزش: {price_change_24h:.1f}%")
        warnings.append("فشار فروش")

    if price_change_1h is not None:
        if price_change_1h > 3:
            score += 3
            reasons.append(f"مومنتوم ۱س مثبت: {price_change_1h:.1f}%")
        elif price_change_1h < -6:
            score -= 4
            warnings.append(f"فشار فروش ۱س: {price_change_1h:.1f}%")

    total_tx = buys + sells
    if total_tx > 20:
        buy_ratio = buys / total_tx
        if buy_ratio >= 0.58:
            score += 8
            reasons.append(f"غلبه خریداران: {buy_ratio*100:.0f}%")
        elif buy_ratio < 0.42:
            score -= 3
            warnings.append("غلبه فروشندگان")

    if age_h is not None:
        if age_h >= 24 * 30:
            score += 4
            reasons.append(f"جفت/بازار بالغ ({age_h/24:.0f} روز)")
        elif age_h < 4:
            score -= 3
            warnings.append(f"بسیار جدید ({age_h:.1f} ساعت)")

    score = max(0, min(100, int(score)))
    return score, reasons, warnings, risk_base, confidence
