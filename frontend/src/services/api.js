import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000'
})

export const searchImage = async (file) => {
  const formData = new FormData()

  formData.append('file', file)

  const response = await api.post(
    '/search',
    formData
  )

  return response.data
}