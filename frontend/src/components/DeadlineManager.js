import React from 'react';
import { List, ListItem, ListItemText } from '@mui/material';

const DeadlineManager = ({ deadlines }) => {
  // TODO: Replace with actual data from the user's college list
  const sampleDeadlines = [
    { name: 'Early Action', date: '2025-11-01' },
    { name: 'Regular Decision', date: '2026-01-01' },
  ];

  return (
    <div>
      <h2>Application Deadlines</h2>
      <List>
        {sampleDeadlines.map((deadline, index) => (
          <ListItem key={index}>
            <ListItemText
              primary={deadline.name}
              secondary={deadline.date}
            />
          </ListItem>
        ))}
      </List>
    </div>
  );
};

export default DeadlineManager;
