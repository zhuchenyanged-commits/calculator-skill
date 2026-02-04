#!/usr/bin/env python3
"""
简单的计算器 Skill
支持基本四则运算
"""

def add(a, b):
    """加法"""
    return a + b

def subtract(a, b):
    """减法"""
    return a - b

def multiply(a, b):
    """乘法"""
    return a * b

def divide(a, b):
    """除法"""
    if b == 0:
        return "错误：除数不能为零"
    return a / b

def calculator():
    """计算器主函数"""
    print("=" * 40)
    print("简易计算器 v1.0")
    print("=" * 40)

    while True:
        print("\n请选择运算：")
        print("1. 加法 (+)")
        print("2. 减法 (-)")
        print("3. 乘法 (*)")
        print("4. 除法 (/)")
        print("0. 退出")

        choice = input("\n请输入选项 (0-4): ").strip()

        if choice == '0':
            print("感谢使用，再见！")
            break

        if choice not in ['1', '2', '3', '4']:
            print("无效选项，请重新选择！")
            continue

        try:
            num1 = float(input("请输入第一个数字: "))
            num2 = float(input("请输入第二个数字: "))

            if choice == '1':
                result = add(num1, num2)
                print(f"\n结果: {num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                print(f"\n结果: {num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                print(f"\n结果: {num1} × {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"\n结果: {num1} ÷ {num2} = {result}")

        except ValueError:
            print("错误：请输入有效的数字！")
        except Exception as e:
            print(f"发生错误: {e}")

if __name__ == "__main__":
    calculator()
