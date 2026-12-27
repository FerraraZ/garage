# Clutch pedal job, change for the cabin trim (file key `pedals`)
Goes in **together with or after** `incoming/cabin` (part `floorMat`, file `interior`), on top of `clutch-pedal/second`. Not before: the part doesn't exist without it.
- Replaces `procedures.js` and `jobs.js`. Nothing else changes.
- The two mat steps now show, lift out and put back the driver's floor mat. It stays off the car in the steps between. The job also loads `interior`.
- Checked with `clutch-pedal/second`, `cabin` of 11:08 UTC and the second body, dash and cluster: `check-data.mjs` all right for this job. The mat's path touches neither seat nor pedals. Pages, checks and steps of the job looked at.
