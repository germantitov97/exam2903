"""Write a function that converts a string from snake_case to camelCase"""
def snake_to_camel(text: str) -> str:
    text = text.lower()
    text = text.replace('_', '')

    return text

print(snake_to_camel("hello_python"))
