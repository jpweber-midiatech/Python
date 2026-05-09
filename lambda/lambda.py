# dobrar = lambda x: x * 2

mostrar_info = lambda **kwargs: ', '.join(f'{k}={v}' for k, v in kwargs.items())

print(mostrar_info(nome="Julia",  idade=29))