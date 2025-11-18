from functools import wraps

def handle_errors(func):
    """
    Decorator để xử lý lỗi chung
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Error in {func.__name__}: {e}")
            return None
    return wrapper