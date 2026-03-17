def get_base_price(service):
    if service == "cleaning":
        return 100
    elif service == "gardening":
        return 120
    elif service == "lawn mowing":
        return 80
    elif service == "hedge trimming":
        return 150
    else:
        return None


print("欢迎使用 HGJ Homekeeping 报价系统")
print("可选服务: cleaning / gardening / lawn mowing / hedge trimming")

service = input("请输入服务类型: ").strip().lower()
base_price = get_base_price(service)

if base_price is None:
    print("服务类型无效，请重新运行程序。")
else:
    hours = float(input("请输入预计工时: "))
    total_price = base_price + (hours - 1) * 40 if hours > 1 else base_price

    print("------ 报价结果 ------")
    print("服务类型:", service)
    print("基础价格: $", base_price)
    print("预计工时:", hours)
    print("总报价: $", total_price)