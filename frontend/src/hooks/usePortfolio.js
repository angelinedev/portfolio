import { useState, useEffect } from 'react';
import { portfolioAPI } from '../services/api';

export const usePortfolio = () => {
  const [portfolioData, setPortfolioData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchPortfolio = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await portfolioAPI.getPortfolio();
      setPortfolioData(data);
    } catch (err) {
      console.error('Error fetching portfolio:', err);
      setError(err.message);
      // Fallback to mock data if API fails
      const { portfolioData: mockData } = await import('../mock/portfolioData');
      setPortfolioData(mockData);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchPortfolio();
  }, []);

  const refetch = () => {
    fetchPortfolio();
  };

  return {
    portfolioData,
    loading,
    error,
    refetch
  };
};

export default usePortfolio;