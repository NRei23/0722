def greeting(func):
    def wrapper(*args, **kwargs):
        print("=====開始=====")
        
        func(*args, **kwargs)

        print("=====結束=====")

    return wrapper

@greeting
def hello():
    print("Hello Python")

hello()