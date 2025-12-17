#!/usr/bin/env python3
"""
mando.py - Asistente de comandos multi-plataforma standalone

Detecta automáticamente el sistema operativo y ajusta el prompt.
Incluye inferencia de IA con fallback automático entre:
- Primario: Gemini 2.5 Flash lite (requiere GEMINI_API_KEY)
- Fallback: llama-server local en puerto 8080

Uso:
    python mando.py <pregunta>
    python mando.py comando para cambiar de directorio
    python mando.py como ver procesos corriendo
"""

import sys
import platform
import os
import json
import requests
from dataclasses import dataclass
from typing import Iterator, Optional

# ============================================================================
# Módulo AI integrado
# ============================================================================

# Constantes
DEFAULT_CONFIG = {
    'temperature': 0.7,
    'max_tokens': 2048,
    'timeout': 60,
    'gemini_endpoint': 'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions',
    'llama_endpoint': 'http://localhost:8080/v1/chat/completions',
    'gemini_model': 'gemini-2.5-flash-lite',
    'llama_model': 'llama-local'
}

# Excepciones
class AIError(Exception):
    """Error base del módulo AI."""
    def __init__(self, message, gemini_error=None, llama_error=None):
        super().__init__(message)
        self.gemini_error = gemini_error
        self.llama_error = llama_error

class ProviderError(AIError):
    """Error específico de un provider."""
    def __init__(self, message, provider, original_error):
        super().__init__(message)
        self.provider = provider
        self.original_error = original_error

# Data Classes
@dataclass
class ChatResponse:
    """Respuesta de chat completion."""
    content: str
    provider_used: str
    model: str
    finish_reason: str = 'stop'
    total_tokens: Optional[int] = None

# Funciones Helper Privadas
def _get_api_key() -> Optional[str]:
    """Obtiene GEMINI_API_KEY del entorno."""
    return os.environ.get('GEMINI_API_KEY')

def _can_use_gemini() -> bool:
    """Verifica si Gemini está disponible."""
    return _get_api_key() is not None

def _prepare_messages(messages: list, system_prompt: Optional[str]) -> list:
    """Agrega system prompt al inicio si se proporciona."""
    if system_prompt:
        return [{"role": "system", "content": system_prompt}, *messages]
    return messages

def _prepare_request(provider: str, messages: list, stream: bool, **kwargs):
    """Prepara URL, headers y payload para el provider."""
    config = {**DEFAULT_CONFIG, **kwargs}

    full_messages = _prepare_messages(messages, config.get('system_prompt'))

    if provider == 'gemini':
        url = config['gemini_endpoint']
        api_key = _get_api_key()
        if not api_key:
            raise ProviderError(
                "GEMINI_API_KEY no encontrada en variables de entorno",
                provider='gemini',
                original_error=None
            )
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        model = config['gemini_model']
    else:  # llama
        url = config['llama_endpoint']
        headers = {'Content-Type': 'application/json'}
        model = config['llama_model']

    payload = {
        'model': model,
        'messages': full_messages,
        'temperature': config['temperature'],
        'max_tokens': config['max_tokens'],
        'stream': stream
    }

    return url, headers, payload, config['timeout']

# Implementación de Providers - No Streaming
def _call_provider(provider: str, messages: list, **kwargs) -> ChatResponse:
    """Llama a un provider específico en modo no-streaming."""
    try:
        url, headers, payload, timeout = _prepare_request(provider, messages, False, **kwargs)

        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=timeout
        )
        response.raise_for_status()

        result = response.json()
        message = result['choices'][0]['message']

        # Algunos modelos (como Qwen3) usan 'reasoning_content' en lugar de 'content'
        content = message.get('content', '')
        if not content and 'reasoning_content' in message:
            content = message['reasoning_content']

        return ChatResponse(
            content=content.strip(),
            provider_used=provider,
            model=result.get('model', payload['model']),
            finish_reason=result['choices'][0].get('finish_reason', 'stop'),
            total_tokens=result.get('usage', {}).get('total_tokens')
        )

    except requests.exceptions.ConnectionError as e:
        raise ProviderError(
            f"No se puede conectar a {provider}",
            provider=provider,
            original_error=e
        )
    except requests.exceptions.Timeout as e:
        raise ProviderError(
            f"Timeout al conectar con {provider}",
            provider=provider,
            original_error=e
        )
    except requests.exceptions.HTTPError as e:
        raise ProviderError(
            f"Error HTTP de {provider}: {e.response.status_code}",
            provider=provider,
            original_error=e
        )
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        raise ProviderError(
            f"Error parseando respuesta de {provider}",
            provider=provider,
            original_error=e
        )
    except Exception as e:
        raise ProviderError(
            f"Error inesperado con {provider}: {e}",
            provider=provider,
            original_error=e
        )

# API Pública
def chat(messages: list, system_prompt: Optional[str] = None, temperature: float = 0.7,
         max_tokens: int = 2048, timeout: int = 60,
         force_provider: Optional[str] = None) -> ChatResponse:
    """
    Chat completion con fallback automático de Gemini a llama-server.

    Args:
        messages: Lista de mensajes con formato [{"role": "user", "content": "..."}]
        system_prompt: Prompt del sistema (opcional)
        temperature: Temperatura de sampling (0.0-2.0)
        max_tokens: Máximo de tokens a generar
        timeout: Timeout en segundos
        force_provider: 'gemini' o 'llama' para forzar un provider específico

    Returns:
        ChatResponse con content, provider_used, model, etc.

    Raises:
        AIError: Si ambos providers fallan
        ProviderError: Si se fuerza un provider y falla
    """
    kwargs = {
        'system_prompt': system_prompt,
        'temperature': temperature,
        'max_tokens': max_tokens,
        'timeout': timeout
    }

    # Forzar llama-server
    if force_provider == 'llama':
        return _call_provider('llama', messages, **kwargs)

    # Forzar Gemini
    if force_provider == 'gemini':
        return _call_provider('gemini', messages, **kwargs)

    # Lógica de fallback automático
    if _can_use_gemini():
        # Intentar Gemini primero
        try:
            return _call_provider('gemini', messages, **kwargs)
        except ProviderError as gemini_error:
            # Fallback a llama-server
            try:
                return _call_provider('llama', messages, **kwargs)
            except ProviderError as llama_error:
                raise AIError(
                    "Ambos providers fallaron",
                    gemini_error=gemini_error,
                    llama_error=llama_error
                )
    else:
        # Sin API key de Gemini, usar llama directamente
        return _call_provider('llama', messages, **kwargs)

# ============================================================================
# Configuración del asistente de comandos
# ============================================================================

# Detectar sistema operativo y configurar prompt apropiado
_os = platform.system()
if _os == "Windows":
    SYSTEM_PROMPT = "You are a Windows PowerShell and CMD assistant. You give short and clear answers with the necessary commands and brief explanations when helpful."
elif _os in ("Linux", "Darwin"):  # Darwin es macOS
    SYSTEM_PROMPT = "You are a Linux/Unix bash assistant. You give short and clear answers with the necessary commands and brief explanations when helpful."
else:
    SYSTEM_PROMPT = "You are a command line assistant. You give short and clear answers with the necessary commands and brief explanations when helpful."

def main():
    """Punto de entrada principal."""
    if len(sys.argv) < 2:
        print("Uso: python mando.py <pregunta>")
        print("Ejemplo: python mando.py comando para cambiar de directorio")
        sys.exit(1)

    # Obtener pregunta del usuario
    question = " ".join(sys.argv[1:])

    # Preparar mensaje
    messages = [{"role": "user", "content": question}]

    try:
        # Usar chat con system_prompt
        # Automáticamente intentará Gemini primero, luego llama-server
        response = chat(
            messages=messages,
            system_prompt=SYSTEM_PROMPT,
            temperature=0.7,
            max_tokens=200
        )

        # Mostrar respuesta sin ruido
        print(response.content)

    except ProviderError as e:
        # Error de un provider específico (cuando se fuerza uno)
        print(f"\nError con {e.provider}: {e}", file=sys.stderr)
        sys.exit(1)

    except AIError as e:
        # Error de ambos providers
        print(f"\nError: {e}", file=sys.stderr)
        if e.gemini_error:
            print(f"  Gemini falló: {e.gemini_error}", file=sys.stderr)
        if e.llama_error:
            print(f"  Llama falló: {e.llama_error}", file=sys.stderr)
        sys.exit(1)

    except Exception as e:
        print(f"\nError inesperado: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
