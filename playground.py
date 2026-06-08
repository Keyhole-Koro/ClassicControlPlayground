import control as ct
import matplotlib.pyplot as plt

s = ct.tf([1, 0], [1])

# 制御対象: 1 / (s(s+1)(s+3))
G = 1 / (s * (s + 1) * (s + 3))

# 比例ゲイン
K = 10

# 開ループ
L = K * G

# 閉ループ: L / (1 + L)
T = ct.feedback(L, 1)

# ステップ応答
t, y = ct.step_response(T)

plt.figure()
plt.plot(t, y)
plt.grid(True)
plt.title("Step response")
plt.xlabel("time")
plt.ylabel("output")
plt.savefig("step_response.png")
print("saved: step_response.png")

# ゲイン余裕・位相余裕
gm, pm, wg, wp = ct.margin(L)

print("gain margin:", gm)
print("phase margin:", pm)
print("gain crossover frequency:", wp)
print("phase crossover frequency:", wg)

# ボード線図
ct.bode_plot(L, dB=True, deg=True)
plt.savefig("bode_plot.png")
print("saved: bode_plot.png")