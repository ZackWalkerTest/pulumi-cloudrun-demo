'use strict';

const express = require('express');

// Constants
const PORT = 8080;
const HOST = '0.0.0.0';

const message = process.env.MESSAGE || 'default-message';

// App
const app = express();

app.get('/', (req, res) => {
  res.send(`
    <html>
      <body style="font-family:sans-serif;padding:40px;">
        <h1>Pulumi Cloud Run Demo</h1>
        <p>Configured message:</p>
        <h2>${message}</h2>
      </body>
    </html>
  `);
});

app.listen(PORT, HOST);

console.log(`Running on http://${HOST}:${PORT}`);