import { useCallback, useRef, useState } from "react";

export function useToasts(duration = 3200) {
  const [toasts, setToasts] = useState([]);
  const nextId = useRef(0);

  const notify = useCallback(
    (type, message) => {
      const id = ++nextId.current;
      setToasts((t) => [...t, { id, type, message }]);
      setTimeout(() => setToasts((t) => t.filter((x) => x.id !== id)), duration);
    },
    [duration]
  );

  return { toasts, notify };
}
