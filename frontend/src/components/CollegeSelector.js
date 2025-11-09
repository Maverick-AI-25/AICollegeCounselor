import React, { useState } from 'react';
import { Autocomplete, TextField } from '@mui/material';

const CollegeSelector = () => {
  const [college, setCollege] = useState(null);
  const [major, setMajor] = useState(null);

  // TODO: Replace with actual data from a database
  const colleges = [
    { label: 'Harvard University' },
    { label: 'Stanford University' },
    { label: 'Massachusetts Institute of Technology (MIT)' },
  ];

  const majors = [
    { label: 'Computer Science' },
    { label: 'Undeclared' },
    { label: 'Electrical Engineering' },
  ];

  return (
    <div>
      <Autocomplete
        disablePortal
        id="college-selector"
        options={colleges}
        sx={{ width: 300 }}
        value={college}
        onChange={(event, newValue) => {
          setCollege(newValue);
        }}
        renderInput={(params) => <TextField {...params} label="College" />}
      />
      <Autocomplete
        disablePortal
        id="major-selector"
        options={majors}
        sx={{ width: 300 }}
        value={major}
        onChange={(event, newValue) => {
          setMajor(newValue);
        }}
        renderInput={(params) => <TextField {...params} label="Major" />}
      />
    </div>
  );
};

export default CollegeSelector;
