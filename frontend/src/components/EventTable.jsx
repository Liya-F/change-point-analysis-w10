import React from 'react'

const EventTable = ({ events }) => {
  return (
    <div style={{ marginTop: '2rem' }}>
      <h2>Matched Events Around Change Points</h2>
      <table className="event-table">
        <thead>
          <tr>
            <th>Event</th>
            <th>Event Date</th>
            <th>Detected Change Point</th>
            <th>Days Apart</th>
            <th>Impact</th>
          </tr>
        </thead>
        <tbody>
          {events.map((e, idx) => (
            <tr key={idx}>
              <td>{e.event}</td>
              <td>{e.event_date}</td>
              <td>{e.change_point}</td>
              <td>{e.days_diff}</td>
              <td>{e.impact}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default EventTable
