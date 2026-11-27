const { Telegraf } = require('telegraf');
const express = require('express'); 
const cors = require('cors');       

const BOT_TOKEN = '8210187853:AAExprTEYmOdH2rw7HbxlJO1z_o2AAWX9kU'; 
const SEU_CHAT_ID = '8156458421'; 


const bot = new Telegraf(BOT_TOKEN);


const app = express();
app.use(cors()); 
app.use(express.json());

bot.start((ctx) => {
  console.log('Interacao: usuario mandou /start');
  ctx.reply('Ola! Eu sou o seu novo assistente virtual.');
});

bot.command('ajuda', (ctx) => {
  console.log('Interacao: usuario mandou /ajuda');
  ctx.reply('Como posso ajudar voce hoje?');
});

function enviarAlertaSistema(mensagem) {
  console.log('Tentando enviar mensagem para o Telegram...');
  bot.telegram.sendMessage(SEU_CHAT_ID, mensagem)
    .then(() => console.log('Sucesso: O Telegram confirmou o recebimento!'))
    .catch((err) => console.error('Erro no envio:', err.message));
}


app.post('/solicitar-revisao', (req, res) => {
    console.log('O usuario apertou a tecla 5 ou clicou no botao no site!');
    
        const mensagemPersonalizada = "⚠️ ATENÇÃO: Uma nova solicitação de revisão foi iniciada!";
    
    enviarAlertaSistema(mensagemPersonalizada);
    
    res.sendStatus(200); 
});
app.post('/solicitar-ajuda', (req, res) => {
    console.log('O usuario apertou a tecla 6 ou clicou no botao de ajuda!');
    
    // Texto personalizado para a opção de Ajuda
    const mensagemAjuda = "🆘 URGENTE: Um usuário solicitou AJUDA imediata pelo painel principal!";
    
    enviarAlertaSistema(mensagemAjuda);
    res.sendStatus(200); 
});

async function iniciarSistema() {
  try {
    console.log('Ligando os motores do bot...');
    bot.launch();
    console.log('Bot totalmente ligado!');

    // Abre a porta 3000 para receber os cliques do arquivo script1.js
    app.listen(3000, () => {
        console.log('Servidor aguardando cliques do HTML na porta 3000!');
    });

  } catch (erro) {
    console.error('Erro critico:', erro.message);
  }
}

iniciarSistema();





