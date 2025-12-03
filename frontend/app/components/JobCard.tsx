import React from 'react';

interface JobCardProps {
    title: string;
    company: string;
    location: string;
    description: string;
    datePosted: string;
}

const JobCard: React.FC<JobCardProps> = ({ title, company, location, description, datePosted }) => {
    return (
        <div className="job-card">
            <h2>{title}</h2>
            <h3>{company}</h3>
            <p>{location}</p>
            <p>{description}</p>
            <p><strong>Date Posted:</strong> {datePosted}</p>
        </div>
    );
};

export default JobCard;