import control as ct
import numpy as np

def evaluate_pid(Kp, Ki, Kd, G):
    s = ct.tf([1, 0], [1])

    C = Kp + Ki / s + Kd * s

    # 開ループ
    L = C * G

    # 閉ループ
    T = ct.feedback(L, 1)

    # 周波数特性由来の指標
    gm, pm, wcg, wcp = ct.margin(L)

    # 時間応答由来の指標
    info = ct.step_info(T)

    overshoot = info["Overshoot"]
    settling_time = info["SettlingTime"]
    steady_state_value = info["SteadyStateValue"]

    steady_state_error = abs(1.0 - steady_state_value)

    cost = 0.0

    # 速く収束してほしい
    cost += settling_time

    # オーバーシュートは小さくしたい
    cost += 0.1 * overshoot

    # 定常偏差は小さくしたい
    cost += 100.0 * steady_state_error

    # 位相余裕が小さすぎたら罰
    if pm < 45:
        cost += 1000.0 * (45 - pm)

    # ゲイン余裕が小さすぎたら罰
    # gm は倍率。たとえば gm=2 ならあと2倍で限界。
    if gm < 2:
        cost += 1000.0 * (2 - gm)

    return cost

s = ct.tf([1, 0], [1])

# 制御対象: 1 / (s(s+1)(s+3))
G = 1 / (s * (s + 1) * (s + 3))

# PIDゲインを指定して評価
cost = evaluate_pid(Kp=10, Ki=1, Kd=5, G=G)
print("cost:", cost)