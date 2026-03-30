import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import API from "../api";

export default function TaskDetails() {
  const { id } = useParams();
  const [task, setTask] = useState(null);

  useEffect(() => {
    API.get(`/tasks/${id}`).then((res) => setTask(res.data));
  }, [id]);

  if (!task) return <p>Loading...</p>;

  return (
    <div>
      <h2>{task.title}</h2>
      <p>{task.description}</p>

      <h3>Comments</h3>
      {task.comments.map((c) => (
        <div key={c.id}>{c.text}</div>
      ))}
    </div>
  );
}