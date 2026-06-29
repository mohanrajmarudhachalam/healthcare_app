import React, { useCallback, useState } from 'react';

export function useToast() {
  const [t, setT] = useState(null);

  const toast = useCallback((opts) => {
    setT({ id: Date.now(), tone: 'ok', ...opts });
    setTimeout(() => setT(null), 3500);
  }, []);

  const render = t ? (
    <div className="fixed bottom-5 right-5 z-50 max-w-[360px]">
      <div
        className={
          'rounded-xl border px-4 py-3 backdrop-blur-xl shadow-[0_15px_40px_-10px_rgba(0,0,0,0.6)] ' +
          (t.tone === 'error'
            ? 'bg-rose-500/10 border-rose-500/40 text-rose-100'
            : 'bg-emerald-500/10 border-emerald-500/40 text-emerald-50')
        }
      >
        <p className="text-[13px] font-bold">{t.title}</p>
        {t.description && (
          <p className="text-[12px] opacity-80 mt-0.5">{t.description}</p>
        )}
      </div>
    </div>
  ) : null;

  return { toast, render };
}

export default useToast;
