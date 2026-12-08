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
        const resposta = await fetch('/notas.json')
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

  function criarNota(titulo, texto) {
    setNotas((atuais) => {
      const proximoId = Math.max(0, ...atuais.map((n) => n.id)) + 1
      return [{ id: proximoId, titulo, texto }, ...atuais]
    })
  }

  const termo = busca.toLowerCase()
  const visiveis = notas.filter((n) =>
    `${n.titulo} ${n.texto}`.toLowerCase().includes(termo),
  )

  return (
    <>
      <header className="topo">
        <h1>Caderno de Estudos</h1>
        <div className="busca">
          <label htmlFor="busca">Buscar</label>
          <input
            id="busca"
            type="search"
            value={busca}
            onChange={(e) => setBusca(e.target.value)}
          />
        </div>
      </header>

      <main className="conteudo">
        <NovaNota onCriar={criarNota} />
        <section aria-labelledby="titulo-notas">
          <h2 id="titulo-notas">Minhas notas ({visiveis.length})</h2>
          {carregando && <p>Carregando…</p>}
          {erro && <p role="alert">Não consegui carregar as notas: {erro}</p>}
          {!carregando && !erro && <ListaDeNotas notas={visiveis} />}
        </section>
      </main>
    </>
  )
}