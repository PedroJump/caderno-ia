export default function NotaCard({ titulo, texto, onExcluir }) {
  return (
    <article className="nota">
      <div className="nota-cabecalho">
        <h3>{titulo}</h3>
        <button
          className="botao-excluir"
          type="button"
          aria-label={`Excluir anotação: ${titulo}`}
          onClick={onExcluir}
        >
          Excluir
        </button>
      </div>
      <p>{texto}</p>
    </article>
  )
}