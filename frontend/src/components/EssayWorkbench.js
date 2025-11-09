import React, { useState } from 'react';
import { TextField, Button } from '@mui/material';

const EssayWorkbench = () => {
  const [essay, setEssay] = useState('');
  const [feedback, setFeedback] = useState('');

  const handleGetFeedback = async () => {
    // TODO: Call the AI agent to get feedback on the essay
    setFeedback('This is some sample feedback from the AI agent.');
  };

  return (
    <div>
      <h2>Essay Workbench</h2>
      <TextField
        id="essay-draft"
        label="Essay Draft"
        multiline
        rows={10}
        value={essay}
        onChange={(e) => setEssay(e.target.value)}
        variant="outlined"
        fullWidth
      />
      <Button variant="contained" onClick={handleGetFeedback}>
        Get Feedback
      </Button>
      <div>
        <h3>AI Feedback</h3>
        <p>{feedback}</p>
      </div>
    </div>
  );
};

export default EssayWorkbench;
