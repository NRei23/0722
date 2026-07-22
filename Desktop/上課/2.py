def decorator(func):
    def wrapper(*args, **kwargs):
        print("函式開始")

        print("接收到的參數：", args)
        
        func(*args, **kwargs)

        print("函式結束")

    return wrapper

@decorator
def hello(name, age):
    print(f"{name} 年齡 {age}")

hello("Tom", 20)