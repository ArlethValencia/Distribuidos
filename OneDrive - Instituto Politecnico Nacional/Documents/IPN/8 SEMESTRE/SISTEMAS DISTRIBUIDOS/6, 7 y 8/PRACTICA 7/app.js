// Registrar el Service Worker
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('sw.js')
            .then(registration => {
                console.log('SW Registrado. Alcance (Scope):', registration.scope);
            })
            .catch(error => {
                console.log('Error al registrar SW:', error);
            });
    });
}

