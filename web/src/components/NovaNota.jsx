import { useState } from 'react'

export default function NovaNota({ onCriar }) {
  const [titulo, setTitulo] = useState('')
  const [texto, setTexto] = useState('')

  function enviar(evento) {
    evento.preventDefault()
    if (!titulo.trim()) return

    onCriar(titulo.trim(), texto.trim())
    setTitulo('')
    setTexto('')
  }

  return (
    <form className="nova-nota" onSubmit={enviar}>
      <h2>Nova nota</h2>

      <label htmlFor="titulo">Título</label>
      <input
        id="titulo"
        value={titulo}
        onChange={(e) => setTitulo(e.target.value)}
        required
      />

      <label htmlFor="texto">Anotação</label>
      <textarea
        id="texto"
        rows="4"
        value={texto}
        onChange={(e) => setTexto(e.target.value)}
      />

      <button type="submit">Salvar nota</button>
    </form>
  )
}