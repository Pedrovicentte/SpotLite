# 🎵 SpotLite

Uma aplicação desktop desenvolvida em **Python + PyQt6** que se conecta à API do Spotify para exibir informações da reprodução atual e controlar o player em tempo real.

O objetivo do projeto é praticar desenvolvimento desktop moderno utilizando APIs REST, autenticação OAuth, programação orientada a objetos e construção de interfaces gráficas com PyQt6.

---

## 📸 Demonstração

> ![GIF Demonstração](assets/demonstração.gif)

*(Adicione um GIF ou imagens da aplicação aqui.)*

---

## ✨ Funcionalidades

- ✅ Login utilizando OAuth 2.0 do Spotify
- ✅ Exibição do nome do usuário
- ✅ Foto de perfil do usuário
- ✅ Nome da playlist atual
- ✅ Nome da música em reprodução
- ✅ Nome do artista
- ✅ Capa do álbum
- ✅ Barra de progresso da música
- ✅ Atualização automática da interface
- ✅ Play
- ✅ Pause
- ✅ Próxima música
- ✅ Música anterior
- ✅ Interface moderna utilizando QSS

---

# 🖥️ Interface

A aplicação é composta por três áreas principais:

### Header

- Avatar do usuário
- Nome da conta Spotify

---

### Informações da música

- Nome da playlist
- Capa do álbum
- Nome da música
- Nome do artista

---

### Player

- Barra de progresso
- Botão Anterior
- Botão Play/Pause
- Botão Próxima

---

# 🏗️ Arquitetura

O projeto foi organizado separando a lógica da interface da comunicação com a API.

```
SpotLite
│
├── assets/
│   ├── style.qss
│   ├── icons
│
├── view/
│   ├── header.py
│   ├── musicwidget.py
│   └── musicplayer.py
│
├── spotify.py
├── main.py
```

### Responsabilidade de cada arquivo

| Arquivo | Responsabilidade |
|----------|-----------------|
| `main.py` | Inicialização da aplicação |
| `spotify.py` | Comunicação com a Spotify Web API |
| `header.py` | Informações do usuário |
| `musicwidget.py` | Informações da música atual |
| `musicplayer.py` | Controles de reprodução |

---

# ⚙️ Tecnologias utilizadas

- Python 3
- PyQt6
- Spotipy
- Spotify Web API
- OAuth 2.0
- Requests
- Python Dotenv
- QSS (Qt Style Sheets)

---

# 📚 Conceitos praticados

Durante o desenvolvimento deste projeto foram aplicados diversos conceitos importantes:

- Programação Orientada a Objetos
- Modularização
- Separação de responsabilidades
- Consumo de APIs REST
- OAuth 2.0
- Atualização automática da interface
- Manipulação de imagens via URL
- Gerenciamento de estados da interface
- Eventos e sinais do PyQt6
- Layouts responsivos do Qt

---

# 🔑 Configuração

## 1. Clone o projeto

```bash
git clone https://github.com/seuusuario/SpotLite.git
```

---

## 2. Crie um ambiente virtual

Windows

```bash
python -m venv .venv
```

Ative

```bash
.venv\Scripts\activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 4. Crie um aplicativo no Spotify

Acesse:

https://developer.spotify.com/dashboard

Crie uma aplicação e obtenha:

- Client ID
- Client Secret

Configure também a Redirect URI.

---

## 5. Crie um arquivo `.env`

```env
CLIENT_ID=SEU_CLIENT_ID

CLIENT_SECRET=SEU_CLIENT_SECRET

REDIRECT_URI=http://127.0.0.1:8888/callback
```

---

## 6. Execute

```bash
python main.py
```

---

# 🔒 Permissões utilizadas

O projeto utiliza os seguintes escopos da Spotify Web API:

```
user-read-private

user-library-read

user-read-playback-state

user-read-currently-playing

user-modify-playback-state
```

Essas permissões permitem:

- Ler informações do usuário
- Ler a música atual
- Obter informações da playlist
- Controlar reprodução
- Pausar músicas
- Iniciar reprodução
- Trocar músicas

---

# 📈 Melhorias futuras

Planejadas para próximas versões:

- [ ] Controle de volume
- [ ] Barra de progresso interativa
- [ ] Tema claro/escuro
- [ ] Atualização otimizada utilizando cache
- [ ] Tratamento completo de exceções
- [ ] Logging da aplicação
- [ ] Testes automatizados
- [ ] Arquitetura MVC/Clean Architecture
- [ ] Empacotamento com PyInstaller
- [ ] Executável para Windows


---

# 🎯 Objetivo do projeto

Este projeto foi desenvolvido com foco em aprendizado e evolução técnica, explorando integração com APIs, desenvolvimento desktop e boas práticas de organização de código utilizando Python.

---

# 👨‍💻 Autor

Pedro Henrique Vicente Silva

LinkedIn:
(https://www.linkedin.com/in/pedro-henrique-vicente-silva-8bb2ab24a/)

GitHub:
(https://github.com/Pedrovicentte)

---