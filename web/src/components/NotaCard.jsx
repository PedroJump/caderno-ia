export default function NotaCard({ titulo, texto }) {
  return (
    <article className="nota">
      <h3>{titulo}</h3>
      <p>{texto}</p>
    </article>
  )
}