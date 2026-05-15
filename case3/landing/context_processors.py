def nonce_processor(request):
    return {
        'nonce': getattr(request, 'nonce', '')
    }
