import { useState } from 'react'

export default function NovaNota({ onCriar }) {
  const [titulo, setTitulo] = useState('')
  const [texto, setTexto] = useState('')

  async function enviar(evento) {
  evento.preventDefault()
  if (!titulo.trim() || !texto.trim()) return

  const sucesso = await onCriar(titulo.trim(), texto.trim())
  if (sucesso) {
    setTitulo('')
    setTexto('')
  }
}
  return (
    <form className="nova-nota" onSubmit={enviar}>
      <p className="sobretitulo">Capture suas ideias</p>
      <h2>Nova anotação</h2>
      <p className="ajuda-formulario">
        Guarde um conceito para consultar depois.
      </p>

      <div className="campo">
        <label htmlFor="titulo">Título</label>
        <input
          id="titulo"
          value={titulo}
          onChange={(e) => setTitulo(e.target.value)}
          required
        />
      </div>

      <div className="campo">
        <label htmlFor="texto">Anotação</label>
        <textarea
          id="texto"
          rows="4"
          value={texto}
          onChange={(e) => setTexto(e.target.value)}
        />
      </div>

      <button className="botao botao-primario" type="submit">
        Salvar anotação
      </button>
    </form>
  )
}