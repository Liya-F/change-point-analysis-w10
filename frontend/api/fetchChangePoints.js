import axios from 'axios'

const fetchChangePoints = async () => {
  try {
    const response = await axios.get('http://localhost:5000/api/change-points')
    return response.data
  } catch (error) {
    console.error('Error fetching change points:', error)
    return []
  }
}

export default fetchChangePoints
