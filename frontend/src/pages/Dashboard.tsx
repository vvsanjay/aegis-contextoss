import { useEffect, useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { projectsAPI } from '../api/projects';
import { useAuthStore } from '../store/authStore';
import { Project } from '../types/api';
import { Link } from 'react-router-dom';

export const Dashboard = () => {
  const { user } = useAuthStore();
  const { data: projects = [], isLoading } = useQuery({
    queryKey: ['projects'],
    queryFn: () => projectsAPI.list().then((res) => res.data),
  });

  return (
    <div className="min-h-screen bg-primary p-8">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">Welcome, {user?.full_name}</h1>
          <p className="text-slate-400">Manage your supply chain projects and monitor drift events</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-secondary p-6 rounded-lg border border-slate-700">
            <div className="text-3xl font-bold text-accent">{projects.length}</div>
            <div className="text-slate-400">Active Projects</div>
          </div>
          <div className="bg-secondary p-6 rounded-lg border border-slate-700">
            <div className="text-3xl font-bold text-green-500">0</div>
            <div className="text-slate-400">Alerts</div>
          </div>
          <div className="bg-secondary p-6 rounded-lg border border-slate-700">
            <div className="text-3xl font-bold text-yellow-500">0</div>
            <div className="text-slate-400">Risk Score</div>
          </div>
        </div>

        <div className="bg-secondary rounded-lg border border-slate-700 p-6">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-2xl font-bold text-white">Projects</h2>
            <Link
              to="/projects/new"
              className="bg-accent hover:bg-blue-600 text-white px-4 py-2 rounded"
            >
              New Project
            </Link>
          </div>

          {isLoading ? (
            <div className="text-slate-400">Loading projects...</div>
          ) : projects.length === 0 ? (
            <div className="text-slate-400 text-center py-8">No projects yet. Create one to get started.</div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {projects.map((project: Project) => (
                <Link
                  key={project.id}
                  to={`/projects/${project.id}`}
                  className="bg-primary p-4 rounded border border-slate-700 hover:border-accent transition"
                >
                  <h3 className="text-white font-semibold mb-2">{project.title}</h3>
                  <p className="text-slate-400 text-sm">{project.description}</p>
                </Link>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
