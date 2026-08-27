const nomeInput = document.getElementById('nome');
const emailInput = document.getElementById('email');
const senhaInput = document.getElementById('senha');
const senhaConfirmInput = document.getElementById('confirmPassword');
let criaTag = document.createElement('label');

document.addEventListener('click', (e) => {
     const elemento = e.target;
     if (elemento === 'btn-submit') {
          
       if (verificaDados()) {
                    
                }
     }
});
