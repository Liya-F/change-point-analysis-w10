import axios from 'axios'

const fetchMatchedEvents = async () => {
  try {
    const response = await axios.get('http://localhost:5000/api/event-impact')
    return response.data
  } catch (error) {
    console.error('Error fetching matched events:', error)
    return []
  }
}

export default fetchMatchedEvents
