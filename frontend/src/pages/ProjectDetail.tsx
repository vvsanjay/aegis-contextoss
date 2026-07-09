import { useParams } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { projectsAPI } from '../api/projects';
import { driftAPI } from '../api/drift';
import { DriftVisualization } from '../components/DriftVisualization';

export const ProjectDetail = () => {
  const { id } = useParams<{ id: string }>();
  const projectId = parseInt(id || '0', 10);

  const { data: project, isLoading: projectLoading } = useQuery({
    queryKey: ['project', projectId],
    queryFn: () => projectsAPI.get(projectId).then((res) => res.data),
  });

  const { data: driftEvents = [], isLoading: driftLoading } = useQuery({
    queryKey: ['drift-events', projectId],
    queryFn: () => driftAPI.listEvents(projectId).then((res) => res.data),
  });

  if (projectLoading) return <div className="text-white p-8">Loading project...</div>;
  if (!project) return <div className="text-white p-8">Project not found</div>;

  return (
    <div className="min-h-screen bg-primary p-8">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">{project.title}</h1>
          <p className="text-slate-400">{project.description}</p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
          <div className="bg-secondary p-6 rounded-lg border border-slate-700">
            <div className="text-sm text-slate-400 mb-2">Total Drift Events</div>
            <div className="text-3xl font-bold text-accent">{driftEvents.length}</div>
          </div>
          <div className="bg-secondary p-6 rounded-lg border border-slate-700">
            <div className="text-sm text-slate-400 mb-2">Average Drift Score</div>
            <div className="text-3xl font-bold text-blue-400">
              {driftEvents.length > 0
                ? (driftEvents.reduce((sum, e) => sum + e.score, 0) / driftEvents.length).toFixed(2)
                : 'N/A'}
            </div>
          </div>
          <div className="bg-secondary p-6 rounded-lg border border-slate-700">
            <div className="text-sm text-slate-400 mb-2">Latest Classification</div>
            <div className="text-lg font-semibold text-yellow-400">
              {driftEvents.length > 0 ? driftEvents[driftEvents.length - 1].classification : 'N/A'}
            </div>
          </div>
        </div>

        {driftLoading ? (
          <div className="text-slate-400">Loading drift events...</div>
        ) : (
          <DriftVisualization events={driftEvents} />
        )}
      </div>
    </div>
  );
};
