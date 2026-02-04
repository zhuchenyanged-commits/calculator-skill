#!/usr/bin/env python3
"""
智能记账本 v2.0
基于计算器功能升级，支持收入支出记录和统计
"""

import json
import os
from datetime import datetime

class ExpenseTracker:
    """记账本主类"""

    def __init__(self, data_file='expenses.json'):
        self.data_file = data_file
        self.transactions = self.load_data()

    def load_data(self):
        """加载交易数据"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_data(self):
        """保存交易数据"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.transactions, f, ensure_ascii=False, indent=2)

    def add_transaction(self, amount, category, description, transaction_type):
        """添加交易记录"""
        transaction = {
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'amount': float(amount),
            'category': category,
            'description': description,
            'type': transaction_type  # 'income' 或 'expense'
        }
        self.transactions.append(transaction)
        self.save_data()
        return transaction

    def calculate_total(self):
        """计算总计（继承自计算器功能）"""
        total_income = sum(t['amount'] for t in self.transactions if t['type'] == 'income')
        total_expense = sum(t['amount'] for t in self.transactions if t['type'] == 'expense')
        balance = total_income - total_expense
        return total_income, total_expense, balance

    def show_statistics(self):
        """显示统计信息"""
        if not self.transactions:
            print("\n暂无交易记录")
            return

        total_income, total_expense, balance = self.calculate_total()

        print("\n" + "=" * 50)
        print("财务统计".center(50))
        print("=" * 50)
        print(f"总收入:   ¥{total_income:.2f}")
        print(f"总支出:   ¥{total_expense:.2f}")
        print(f"结余:     ¥{balance:.2f}")
        print("=" * 50)

        # 分类统计
        print("\n分类支出统计:")
        expense_by_category = {}
        for t in self.transactions:
            if t['type'] == 'expense':
                category = t['category']
                expense_by_category[category] = expense_by_category.get(category, 0) + t['amount']

        for category, amount in sorted(expense_by_category.items(), key=lambda x: x[1], reverse=True):
            print(f"  {category}: ¥{amount:.2f}")

    def show_history(self, limit=10):
        """显示最近交易记录"""
        if not self.transactions:
            print("\n暂无交易记录")
            return

        print(f"\n最近 {min(limit, len(self.transactions))} 条交易记录:")
        print("-" * 80)
        for transaction in self.transactions[-limit:][::-1]:
            type_symbol = "收入" if transaction['type'] == 'income' else "支出"
            print(f"{transaction['date']} | {type_symbol} | ¥{transaction['amount']:.2f} | "
                  f"{transaction['category']} | {transaction['description']}")
        print("-" * 80)

    def delete_last_transaction(self):
        """删除最后一条记录"""
        if not self.transactions:
            print("\n暂无记录可删除")
            return False

        deleted = self.transactions.pop()
        self.save_data()
        print(f"\n已删除: {deleted['description']} (¥{deleted['amount']:.2f})")
        return True


def main():
    """主程序"""
    tracker = ExpenseTracker()

    # 预设分类
    income_categories = ['工资', '奖金', '投资收益', '兼职', '其他收入']
    expense_categories = ['餐饮', '交通', '购物', '娱乐', '住房', '医疗', '教育', '其他支出']

    print("=" * 50)
    print("智能记账本 v2.0".center(50))
    print("=" * 50)

    while True:
        print("\n请选择操作:")
        print("1. 💰 记录收入")
        print("2. 💸 记录支出")
        print("3. 📊 查看统计")
        print("4. 📜 查看记录")
        print("5. 🗑️  删除最后一条")
        print("0. 🚪 退出")

        choice = input("\n请输入选项 (0-5): ").strip()

        if choice == '0':
            print("\n感谢使用，再见！")
            break

        elif choice == '1':
            # 记录收入
            try:
                amount = float(input("\n请输入收入金额: ¥"))
                print("\n选择分类:")
                for i, cat in enumerate(income_categories, 1):
                    print(f"{i}. {cat}")
                cat_choice = int(input("请选择分类 (1-5): ")) - 1
                category = income_categories[cat_choice]
                description = input("请输入备注: ").strip() or "无备注"

                tracker.add_transaction(amount, category, description, 'income')
                print(f"\n✅ 已记录收入: ¥{amount:.2f} - {category}")

            except (ValueError, IndexError):
                print("\n❌ 输入无效，请重新操作")

        elif choice == '2':
            # 记录支出
            try:
                amount = float(input("\n请输入支出金额: ¥"))
                print("\n选择分类:")
                for i, cat in enumerate(expense_categories, 1):
                    print(f"{i}. {cat}")
                cat_choice = int(input("请选择分类 (1-8): ")) - 1
                category = expense_categories[cat_choice]
                description = input("请输入备注: ").strip() or "无备注"

                tracker.add_transaction(amount, category, description, 'expense')
                print(f"\n✅ 已记录支出: ¥{amount:.2f} - {category}")

            except (ValueError, IndexError):
                print("\n❌ 输入无效，请重新操作")

        elif choice == '3':
            # 查看统计
            tracker.show_statistics()

        elif choice == '4':
            # 查看记录
            try:
                limit = int(input("\n显示最近多少条记录？(默认10): ") or "10")
                tracker.show_history(limit)
            except ValueError:
                tracker.show_history()

        elif choice == '5':
            # 删除最后一条
            if input("\n确认删除最后一条记录？(y/n): ").lower() == 'y':
                tracker.delete_last_transaction()

        else:
            print("\n❌ 无效选项，请重新选择")


if __name__ == "__main__":
    main()
