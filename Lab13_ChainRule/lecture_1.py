import numpy as np

x = np.array([
    [73, 93, 89, 96, 73], # 퀴즈 1
    [80, 88, 91, 98, 66], # 퀴즈 2
    [75, 93, 90, 100, 70] # 중간고사
])

w = np.array([[0.5],[0.3],[1.2]])
b = 1.5

y = np.array([152, 185, 180, 196, 142])

# (1 * 3) @ (3 * 5) -> (1 * 5)
H = w.T @ x + b

print("예측값 : ", H)
print("실제값 : ", y)
print("예측값 모양 : ", H.shape)
print(f"MSE : {np.mean((H-y) ** 2 ):.3f}")