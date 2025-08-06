import React from 'react'
import {
  LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, ReferenceDot, ResponsiveContainer
} from 'recharts'

const ChangePointChart = ({ data, events }) => {
  const enrichedData = data.map(item => ({
    ...item,
    eventLabel: events.find(e => e.change_point === item.date)?.event || null,
  }))

  return (
    <div style={{ marginTop: '2rem' }}>
      <h2>Change Point Detection</h2>
      <ResponsiveContainer width="100%" height={400}>
        <LineChart data={enrichedData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="date" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="price" stroke="#007bff" strokeWidth={2} />
          {enrichedData.map((entry, index) =>
            entry.eventLabel ? (
              <ReferenceDot
                key={index}
                x={entry.date}
                y={entry.price}
                r={5}
                fill="red"
                stroke="none"
                label={{ value: entry.eventLabel, position: 'top', fontSize: 10 }}
              />
            ) : null
          )}
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}

export default ChangePointChart
