import secrets
from django.utils.deprecation import MiddlewareMixin


class NonceMiddleware(MiddlewareMixin):
    """Middleware для добавления nonce в шаблоны"""

    def process_request(self, request):
        # Генерируем nonce для каждого запроса
        request.nonce = secrets.token_urlsafe(32)

    def process_response(self, request, response):
        # Добавляем CSP заголовок с nonce
        if hasattr(request, "nonce"):
            csp = f"style-src 'self' 'nonce-{request.nonce}'; script-src 'self' 'nonce-{request.nonce}';"
            response["Content-Security-Policy"] = csp
        return response
