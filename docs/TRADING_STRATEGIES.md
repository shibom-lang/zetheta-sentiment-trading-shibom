# ZeTheta Social Sentiment Trading Engine — Trading Strategies & Risk
**CIN:** U62012MH2023PTC410415  
**Confidentiality:** Strictly Private & Confidential

## 1. Multi-Factor Composite Signal

Signals combine four orthogonal factors:
$$\text{Composite Score} = 0.30 \cdot S_{\text{sentiment}} + 0.25 \cdot S_{\text{volume}} + 0.25 \cdot S_{\text{momentum}} + 0.20 \cdot S_{\text{influencer}}$$

* **Sentiment Signal:** Z-score normalized over rolling 100-event window with $\tanh$ scaling:
  $$z = \frac{\mu_{\text{recent}} - \mu_{\text{historical}}}{\sigma_{\text{historical}}}, \quad S_{\text{sentiment}} = \tanh(z)$$
* **Volume Signal:** Compares current volume to rolling baseline average ($V_{\text{ratio}} = V_{\text{curr}} / V_{\text{avg}}$). Spikes $> 1.8\times$ trigger alerts.
* **Momentum Signal:** Velocity difference between recent 5-period mean and previous 5-period mean.
* **Influencer Signal:** Weights mentions by follower count, verified status, and historical accuracy.

### Action Thresholds
* **BUY Signal:** Composite $> 0.55$
* **SELL Signal:** Composite $< -0.55$
* **Contrarian Reversal:** If sentiment $> 0.85$ (95th percentile euphoria) without institutional volume, fade with a SELL order.

---

## 2. Risk Management & Position Sizing

### 2.1 Kelly Criterion Sizing
$$f^* = \frac{p \cdot b - q}{b} = \frac{p \cdot (W/L) - (1 - p)}{W/L}$$
* Parameters: $p = 0.55$, $W = 0.015$, $L = 0.010$.
* Hard ceiling: $f^* \le 0.25$ (Quarter-Kelly protection).
* Position Size $= \text{Account Value} \times 0.02 \times (\text{Strength} \cdot \text{Confidence}) \times (f^* / 0.25)$.
* Maximum single asset position cap: 5% of portfolio.

### 2.2 Circuit Breakers
1. **Daily Loss Limit:** If daily portfolio losses reach -2.0%, the circuit breaker trips and halts all new orders for the remainder of the session.
2. **Correlation Cap:** Maximum 2 correlated crypto positions and 3 tech equities.
3. **Volatility Filter:** Halts strategy execution if market VIX $> 30.0$.
