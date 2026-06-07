from django.http import HttpResponse
from django.template.loader import get_template

class Render:
    @staticmethod
    def render(path: str, params: dict):
        template = get_template(path)
        html = template.render(params)
        return HttpResponse(html)