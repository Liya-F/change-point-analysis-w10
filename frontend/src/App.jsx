import React, { useEffect, useState } from 'react'
import ChangePointChart from './components/ChangePointChart'
import EventTable from './components/EventTable'
import fetchChangePoints from './api/fetchChangePoints'
import fetchMatchedEvents from './api/fetchMatchedEvents'

const App = () => {
  const [changePoints, setChangePoints] = useState([])
  const [events, setEvents] = useState([])

  useEffect(() => {
    fetchChangePoints().then(data => setChangePoints(data))
    fetchMatchedEvents().then(data => setEvents(data))
  }, [])

  return (
    <div className="container">
      <h1>Brent Oil Change Point Dashboard</h1>
      <ChangePointChart data={changePoints} events={events} />
      <EventTable events={events} />
    </div>
  )
}

export default App
