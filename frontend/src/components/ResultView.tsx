import { resultImageUrl } from "../api/client";
import type { TryOnData } from "../api/types";

interface ResultViewProps {
  originalUrl: string;
  result: TryOnData;
  downloading: boolean;
  downloadError: string | null;
  onDownload: () => void;
  onReset: () => void;
}

export default function ResultView({
  originalUrl,
  result,
  downloading,
  downloadError,
  onDownload,
  onReset,
}: ResultViewProps) {
  return (
    <div className="flex flex-col gap-6">
      <div className="grid grid-cols-1 gap-6 sm:grid-cols-2">
        <figure className="flex flex-col gap-2">
          <img
            src={originalUrl}
            alt="Original"
            className="aspect-square w-full rounded-2xl object-cover ring-1 ring-slate-200"
          />
          <figcaption className="text-center text-xs font-medium uppercase tracking-wide text-slate-400">
            Original
          </figcaption>
        </figure>
        <figure className="flex flex-col gap-2">
          <img
            src={resultImageUrl(result.result_id)}
            alt="Generated try-on"
            className="aspect-square w-full rounded-2xl object-cover ring-2 ring-indigo-300"
          />
          <figcaption className="text-center text-xs font-medium uppercase tracking-wide text-indigo-400">
            Try-On Result
          </figcaption>
        </figure>
      </div>

      {downloadError && (
        <p className="text-center text-sm font-medium text-rose-600">
          {downloadError}
        </p>
      )}

      <div className="flex flex-col gap-3 sm:flex-row">
        <button
          type="button"
          onClick={onDownload}
          disabled={downloading}
          className="flex-1 rounded-xl bg-indigo-600 px-5 py-3 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:opacity-60"
        >
          {downloading ? "Preparing download…" : "Download image"}
        </button>
        <button
          type="button"
          onClick={onReset}
          className="flex-1 rounded-xl border border-slate-200 bg-white px-5 py-3 text-sm font-semibold text-slate-600 transition hover:bg-slate-50"
        >
          Start over
        </button>
      </div>
    </div>
  );
}
