# Como Transformar este Jogo num APK de Android

Como o jogo foi feito usando tecnologias Web (HTML/JS/Threes.js), a forma mais fácil e rápida de transformá-lo num App de Android (APK) sem precisar instalar pesados ambientes de desenvolvimento (como Android Studio ou Node.js/Cordova) é usando um *"Web to APK Wrapper"*.

Aqui estão os passos exatos de como fazer isso em 2 minutos e de forma gratuita:

### Opção 1: Usando um conversor online (Mais fácil)

1. Existe um serviço gratuito e muito popular chamado **WebIntoApp** ou **AppGeyser**.
2. Hospede o seu jogo online gratuitamente. A maneira mais fácil é criar uma conta no [GitHub](https://github.com/), criar um repositório, colocar o arquivo `index.html` lá dentro e ativar o **GitHub Pages** (nas configurações do repositório). Isso vai te dar um link (ex: `https://seu-nome.github.io/cobra3d/`).
3. Vá para [WebIntoApp.com](https://www.webintoapp.com/) ou [AppGeyser](https://appsgeyser.com/create/website/).
4. Cole o link do seu jogo no campo de URL.
5. Siga os passos na tela (você pode escolher o ícone do App e o nome "Snake 3D").
6. Clique em **Build/Make App**.
7. O site vai gerar um ficheiro `.apk`. Basta descarregar para o seu telemóvel e instalar!

---

### Aviso sobre Controlos em Telemóveis 📱

O jogo atualmente usa **Teclado e Rato** para controlar a câmera e a cobra. Telemóveis usam ecrã tátil (Touch).
Se fores jogar no telemóvel, o jogo vai precisar de botões no ecrã (um joystick virtual) para se poder jogar. 

Se quiseres que eu adicione os controlos de *Touch* (joystick na tela + área de deslizar para mover a câmara) diretamente no código do jogo para que fique 100% pronto para jogar no telemóvel, basta pedires!
