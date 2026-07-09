import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { DriftEvent } from '../types/api';

interface DriftVisualizationProps {
  events: DriftEvent[];
}

export const DriftVisualization = ({ events }: DriftVisualizationProps) => {
  const data = events
    .sort((a, b) => new Date(a.created_at).getTime() - new Date(b.created_at).getTime())
    .map((event) => ({
      date: new Date(event.created_at).toLocaleDateString(),
      score: event.score,
      classification: event.classification,
    }));

  return (
    <div className="w-full h-96 bg-secondary p-4 rounded-lg border border-slate-700">
      <h3 className="text-white font-semibold mb-4">Drift Score Timeline</h3>
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="#475569" />
          <XAxis dataKey="date" stroke="#94a3b8" />
          <YAxis stroke="#94a3b8" />
          <Tooltip
            contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569' }}
            labelStyle={{ color: '#e2e8f0' }}
          />
          <Legend />
          <Line type="monotone" dataKey="score" stroke="#3b82f6" dot={{ fill: '#3b82f6' }} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};
