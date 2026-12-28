import { useEffect, useState } from 'react'
import ListaDeNotas from './components/ListaDeNotas.jsx'
import NovaNota from './components/NovaNota.jsx'

export default function App() {
  const [notas, setNotas] = useState([])
  const [busca, setBusca] = useState('')
  const [carregando, setCarregando] = useState(true)
  const [erro, setErro] = useState(null)

  useEffect(() => {
    let cancelado = false

    async function carregar() {
      try {
        const resposta = await fetch('http://127.0.0.1:8000/notas')
        if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`)
        const dados = await resposta.json()
        if (!cancelado) setNotas(dados)
      } catch (e) {
        if (!cancelado) setErro(e.message)
      } finally {
        if (!cancelado) setCarregando(false)
      }
    }

    carregar()
    return () => {
      cancelado = true
    }
  }, [])

  async function criarNota(titulo, texto) {
  try {
    const resposta = await fetch('http://127.0.0.1:8000/notas', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ titulo, texto }),
    })
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`)
    const nova = await resposta.json()
    setNotas((atuais) => [nova, ...atuais])
    return true
  } catch (e) {
    alert(`Erro ao criar nota: ${e.message}`)
    return false
  }
}
async function excluirNota(id, titulo) {
  if (!window.confirm(`Deseja excluir "${titulo}"?`)) return
  try {
    const resposta = await fetch(`http://127.0.0.1:8000/notas/${id}`, {
      method: 'DELETE',
    })
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`)
    setNotas((atuais) => atuais.filter((nota) => nota.id !== id))
  } catch (e) {
    alert(`Erro ao excluir nota: ${e.message}`)
  }
}

  const termo = busca.toLowerCase()
  const visiveis = notas.filter((n) =>
    `${n.titulo} ${n.texto}`.toLowerCase().includes(termo),
  )

  return (
    <div className="app-shell">
      <header className="topo">
        <div className="marca">
          <span className="marca-icone" aria-hidden="true">
            C
          </span>
          <div>
            <p className="sobretitulo">Caderno digital</p>
            <h1>Caderno de Estudos</h1>
          </div>
        </div>
        <div className="busca">
          <label htmlFor="busca">Buscar anotações</label>
          <input
            id="busca"
            type="search"
            value={busca}
            placeholder="Título ou palavra-chave"
            onChange={(e) => setBusca(e.target.value)}
          />
        </div>
      </header>

      <main className="conteudo">
        <section className="secao-notas" aria-labelledby="titulo-notas">
          <div className="cabecalho-secao">
            <div>
              <p className="sobretitulo">Sua biblioteca</p>
              <h2 id="titulo-notas">Minhas anotações</h2>
            </div>
            <span className="contador" aria-live="polite">
              {visiveis.length}{' '}
              {visiveis.length === 1 ? 'anotação' : 'anotações'}
            </span>
          </div>
          {carregando && <p className="mensagem-status">Carregando anotações…</p>}
          {erro && (
            <p className="mensagem-erro" role="alert">
              Não foi possível carregar as anotações: {erro}
            </p>
          )}
          {!carregando && !erro && (
            <ListaDeNotas
              notas={visiveis}
              totalNotas={notas.length}
              busca={busca}
              onLimparBusca={() => setBusca('')}
              onExcluir={excluirNota}
            />
          )}
        </section>
        <NovaNota onCriar={criarNota} />
      </main>
    </div>
  )
}