from datetime import datetime, timezone

# 打印欢迎信息
print("Hello, GitHub Actions!")

# 打印当前时间
print("Current UTC time:", datetime.now(timezone.utc))

# 进行简单的数学计算
a = 100
b = 200

print("Calculation result:", a + b)

print("Program completed successfully!")