def format_elements(elements):
    return '\n'.join(str(i) for i in elements)

class page:
    def __init__(self, lang, charset, style, title, elements=None):
        self.lang = lang
        self.charset = charset
        self.style = style
        self.title = title
        if elements is None:
            self.elements = []
        else:
            self.elements = elements

    def __str__(self):
        return '''
<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="{charset}" />
    <title>{title}</title>
    <style>{style}</style>
</head>
<body>
{elements}
</body>
</html>'''.format(
        lang=self.lang,
        charset=self.charset,
        style = self.style,
        title=self.title,
        elements=format_elements(self.elements))

class h1:
    def __init__(self, text):
        self.text = text
    def __str__(self):
        return ('<h1>' + self.text + '</h1>')
    
# Тег div
class div:
    def __init__(self, elements=None, **attrs):
        self.elements = elements if elements is not None else []
        self.attrs = attrs  # дополнительные атрибуты

    def __str__(self):
        attr_str = ' '.join(f"{k}='{v}'" for k,v in self.attrs.items())
        if attr_str:
            start_tag = f"<div {attr_str}>"
        else:
            start_tag = "<div>"
        inner_html = ''.join(str(e) for e in self.elements)
        return f"{start_tag}{inner_html}</div>"

# Тег a (ссылка)
class a:
    def __init__(self, href, text):
        self.href = href
        self.text = text

    def __str__(self):
        return f"<a href='{self.href}'>{self.text}</a>"

# Тег span
class span:
    def __init__(self, text, **attrs):
        self.text = text
        self.attrs = attrs

    def __str__(self):
        attr_str = ' '.join(f"{k}='{v}'" for k,v in self.attrs.items())
        if attr_str:
            return f"<span {attr_str}>{self.text}</span>"
        else:
            return f"<span>{self.text}</span>"

# Тег ul (список)
class ul:
    def __init__(self, items=None):
        self.items = items if items is not None else []

    def __str__(self):
        items_html = ''.join(str(item) for item in self.items)
        return f"<ul>{items_html}</ul>"

# Тег li (элемент списка)
class li:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<li>{self.text}</li>"

# Тег p (параграф)
class p:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<p>{self.text}</p>"

# Тег img
class img:
    def __init__(self, src, alt=''):
        self.src = src
        self.alt = alt

    def __str__(self):
        return f"<img src='{self.src}' alt='{self.alt}'>"

# Тег br (перенос строки)
class br:
    def __str__(self):
        return "<br>"

# Тег script
class script:
    def __init__(self, code):
        self.code = code

    def __str__(self):
        return f"<script>{self.code}</script>"
    
class h2:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<h2>{self.text}</h2>"
    
class h3:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<h3>{self.text}</h3>"
    
class h4:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<h4>{self.text}</h4>"
    
class h5:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<h5>{self.text}</h5>"
    
class h6:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return f"<h6>{self.text}</h6>"
    
class form:
    def __init__(self, action='', method='get', elements=None, **attrs):
        self.action = action
        self.method = method
        self.elements = elements if elements is not None else []
        self.attrs = attrs

    def __str__(self):
        # Собираем дополнительные атрибуты
        attr_str = ' '.join(f"{k}='{v}'" for k, v in self.attrs.items())
        # Формируем строку элементов внутри формы
        inner_html = ''.join(str(element) for element in self.elements)
        # Создаем тег формы с атрибутами
        return f"<form action='{self.action}' method='{self.method}' {attr_str}>{inner_html}</form>"
    
class style:
    def __init__(self, css):
        self.css = css

    def __str__(self):
        return f"<style>{self.css}</style>"
    
class input:
    def __init__(self, type='text', name=None, value=None, placeholder=None, **attrs):
        self.type = type
        self.name = name
        self.value = value
        self.placeholder = placeholder
        self.attrs = attrs

    def __str__(self):
        attr_str = f'type="{self.type}"'
        if self.name:
            attr_str += f' name="{self.name}"'
        if self.value:
            attr_str += f' value="{self.value}"'
        if self.placeholder:
            attr_str += f' placeholder="{self.placeholder}"'
        for key, val in self.attrs.items():
            attr_str += f' {key}="{val}"'
        return f'<input {attr_str}>'
    
class button:
    def __init__(self, content='Кнопка', type='button', id=None, class_=None, **attrs):
        self.content = content
        self.type = type
        self.id = id
        self.class_ = class_
        self.attrs = attrs

    def __str__(self):
        attr_str = f'type="{self.type}"'
        if self.id:
            attr_str += f' id="{self.id}"'
        if self.class_:
            attr_str += f' class="{self.class_}"'
        for key, val in self.attrs.items():
            attr_str += f' {key}="{val}"'
        return f'<button {attr_str}>{self.content}</button>'

# Таблица
class table:
    def __init__(self, elements=None, **attrs):
        self.elements = elements if elements is not None else []
        self.attrs = attrs

    def __str__(self):
        attr_str = ' '.join(f"{k}='{v}'" for k,v in self.attrs.items())
        if attr_str:
            start_tag = f"<table {attr_str}>"
        else:
            start_tag = "<table>"
        inner_html = ''.join(str(e) for e in self.elements)
        return f"{start_tag}{inner_html}</table>"

# Строка таблицы
class tr:
    def __init__(self, elements=None, **attrs):
        self.elements = elements if elements is not None else []
        self.attrs = attrs

    def __str__(self):
        attr_str = ' '.join(f"{k}='{v}'" for k,v in self.attrs.items())
        if attr_str:
            start_tag = f"<tr {attr_str}>"
        else:
            start_tag = "<tr>"
        inner_html = ''.join(str(e) for e in self.elements)
        return f"{start_tag}{inner_html}</tr>"

# Ячейка таблицы (обычная)
class td:
    def __init__(self, content='', **attrs):
        self.content = content
        self.attrs = attrs

    def __str__(self):
        attr_str = ' '.join(f"{k}='{v}'" for k,v in self.attrs.items())
        if attr_str:
            start_tag = f"<td {attr_str}>"
        else:
            start_tag = "<td>"
        return f"{start_tag}{self.content}</td>"

# Ячейка заголовка таблицы
class th:
    def __init__(self, content='', **attrs):
        self.content = content
        self.attrs = attrs

    def __str__(self):
        attr_str = ' '.join(f"{k}='{v}'" for k,v in self.attrs.items())
        if attr_str:
            start_tag = f"<th {attr_str}>"
        else:
            start_tag = "<th>"
        return f"{start_tag}{self.content}</th>"