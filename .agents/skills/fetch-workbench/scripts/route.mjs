// Policy input comes from the host. A plan is never a grant of authority.
export function plan(task, verified) {
  if (!verified || typeof verified !== 'object') throw Error('missing capability record');
  const has = name => Object.hasOwn(verified, name) && verified[name] === true;
  if (task === 'explain') return ['answer'];
  if (task === 'review') {
    if (!has('canDelegate') || !has('canPost') || !has('knownReviewer') || !has('quota'))
      return ['review-locally'];
    return ['review-once', 'verify-locally'];
  }
  if (!['read','save'].includes(task)) throw Error('unknown task');
  if (!has('pin')) return ['request-digest'];
  const actions = [];
  if (has('cache')) actions.push('read-cache');
  else if (has('canGet') && has('approvedSource')) actions.push('host-get');
  else return ['request-input'];
  actions.push('verify-bytes');
  if (task === 'save') {
    if (!has('canWrite') || !has('space')) actions.push('return-inline-only');
    else actions.push('write-new', 'reopen-and-compare');
  }
  return actions;
}
