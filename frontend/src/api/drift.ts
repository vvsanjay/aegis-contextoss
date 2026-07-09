import client from './client';
import { DriftEvent } from '../types/api';

export const driftAPI = {
  listEvents: (projectId: number) => client.get<DriftEvent[]>(`/drift/events?project_id=${projectId}`),
  scoreText: (projectId: number, baselineText: string, currentText: string) =>
    client.post<DriftEvent>('/drift/score', {
      project_id: projectId,
      baseline_text: baselineText,
      current_text: currentText,
    }),
  getStats: (projectId: number) => client.get(`/drift/stats?project_id=${projectId}`),
};
