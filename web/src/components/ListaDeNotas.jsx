import NotaCard from './NotaCard.jsx'

export default function ListaDeNotas({
  notas,
  totalNotas,
  busca,
  onLimparBusca,
  onExcluir,
}) {
  if (notas.length === 0) {
    const buscaAtiva = Boolean(busca.trim()) && totalNotas > 0

    return (
      <div className="estado-vazio" role="status">
        <span className="estado-vazio-icone" aria-hidden="true">
          {buscaAtiva ? '?' : '+'}
        </span>
        <h3>
          {buscaAtiva
            ? 'Nenhuma anotação encontrada'
            : 'Seu caderno está pronto'}
        </h3>
        <p>
          {buscaAtiva
            ? 'Tente outra palavra ou limpe a busca para ver suas anotações.'
            : 'Use o formulário para registrar sua primeira anotação.'}
        </p>
        {buscaAtiva && totalNotas > 0 && (
          <button
            className="botao botao-secundario"
            type="button"
            onClick={onLimparBusca}
          >
            Limpar busca
          </button>
        )}
      </div>
    )
  }

  return (
    <ul className="grade">
      {notas.map((nota) => (
        <li key={nota.id}>
          <NotaCard
            titulo={nota.titulo}
            texto={nota.texto}
            onExcluir={() => onExcluir(nota.id, nota.titulo)}
          />
        </li>
      ))}
    </ul>
  )
}