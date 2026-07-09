import client from './client';
import { Project } from '../types/api';

export const projectsAPI = {
  list: () => client.get<Project[]>('/projects'),
  get: (id: number) => client.get<Project>(`/projects/${id}`),
  create: (data: Partial<Project>) => client.post<Project>('/projects', data),
  update: (id: number, data: Partial<Project>) => client.put<Project>(`/projects/${id}`, data),
  delete: (id: number) => client.delete(`/projects/${id}`),
};
