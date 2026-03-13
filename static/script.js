function salvar(){

let texto = document.getElementById("texto").value

fetch("/salvar",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({texto:texto})
})
.then(()=>location.reload())

}


function editar(btn){

let linha = btn.parentElement.parentElement

let id = linha.children[0].innerText
let texto = linha.children[1].innerText

fetch("/editar",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({id:id,texto:texto})
})

}


function apagar(btn){

let linha = btn.parentElement.parentElement
let id = linha.children[0].innerText

fetch("/apagar",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({id:id})
})
.then(()=>location.reload())

}


function buscar(){

let filtro = document.getElementById("busca").value.toLowerCase()

let linhas = document.querySelectorAll("#tabela tbody tr")

linhas.forEach(l => {

let texto = l.children[1].innerText.toLowerCase()

l.style.display = texto.includes(filtro) ? "" : "none"

})

}
