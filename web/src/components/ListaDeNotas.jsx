import NotaCard from './NotaCard.jsx'

export default function ListaDeNotas({ notas }) {
  if (notas.length === 0) {
    return <p>Nenhuma nota encontrada.</p>
  }

  return (
    <ul className="grade">
      {notas.map((nota) => (
        <li key={nota.id}>
          <NotaCard titulo={nota.titulo} texto={nota.texto} />
        </li>
      ))}
    </ul>
  )
}