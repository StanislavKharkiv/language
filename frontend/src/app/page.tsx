import Translator from "@/components/Translator";

async function getModels() {
  const res = await fetch(
  `${process.env.NEXT_SERVER_SIDE_API_URL}/models`,
  { next: { revalidate: 3600 } }
)
  if (!res.ok) throw new Error("Failed to fetch models");
  return await res.json();
}

export default async function Home() {
  const data = await getModels();
  return <Translator models={data.models} />;
}
