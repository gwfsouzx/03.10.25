class UsuarioModel:
    _usuarios = [
        {'id':1, 'nome':'Ana Silva', 'email':'ana@email.com' },
        {'id':2, 'nome':'Bruno Costa', 'email':'bruno@email.com'}
    ]

    _next_id = 3

    def get_todos(self):
        return self._usuarios