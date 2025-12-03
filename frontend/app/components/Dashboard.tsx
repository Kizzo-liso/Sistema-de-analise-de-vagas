import React, { useEffect, useState } from 'react';
import useJobs from '../hooks/useJobs';
import JobCard from './JobCard';

const Dashboard: React.FC = () => {
    const { jobs, loading, error } = useJobs();

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>Error loading jobs: {error.message}</div>;
    }

    return (
        <div>
            <h1>Job Market Dashboard</h1>
            <div className="job-list">
                {jobs.map(job => (
                    <JobCard key={job.id} job={job} />
                ))}
            </div>
        </div>
    );
};

export default Dashboard;