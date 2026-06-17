import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function formatNumber(value: number, decimals: number = 2): string {
  return value.toFixed(decimals)
}

export function formatCurrency(value: number, currency: string = 'USD', unit: string = 'Mn'): string {
  return `${currency} ${value.toFixed(2)} ${unit}`
}

// EUR/USD conversion rate (1 USD = 0.92 EUR)
export const EUR_RATE = 0.92

// Get conversion rate for a given currency (from USD)
export function getConversionRate(currency: 'USD' | 'EUR'): number {
  return currency === 'EUR' ? EUR_RATE : 1
}

// Get currency symbol based on currency preference
export function getCurrencySymbol(currency: 'USD' | 'EUR'): string {
  return currency === 'EUR' ? '€' : '$'
}

// Format unit based on currency preference
export function formatUnit(unit: string, currency: 'USD' | 'EUR'): string {
  if (currency === 'EUR') {
    return unit.replace('USD Million', 'EUR Million').replace('USD', 'EUR')
  }
  return unit
}

// Format number in standard US format
export function formatIndianNumber(value: number, decimals: number = 2): string {
  return value.toFixed(decimals)
}

// Format currency value based on currency preference
export function formatCurrencyValue(value: number, currency: 'USD' | 'EUR', showUnit: boolean = true): string {
  const rate = getConversionRate(currency)
  const converted = value * rate
  const symbol = getCurrencySymbol(currency)
  const currencyCode = currency

  if (converted >= 1000000) {
    return `${symbol} ${(converted / 1000000).toFixed(2)} Million`
  }
  return `${symbol} ${converted.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`
}

export function formatPercentage(value: number, decimals: number = 2): string {
  return `${value.toFixed(decimals)}%`
}

export function calculateGrowth(startValue: number, endValue: number): number {
  if (startValue === 0) return 0
  return ((endValue - startValue) / startValue) * 100
}

