import { useState } from 'react'
import type { AllSkusData, FourSystemData, SkuSummary } from '../types'
import { formatCount, formatCurrency, formatWeight, formatClass } from '../utils/format'

interface PortfolioViewProps {
  data: AllSkusData
  fourSystem: FourSystemData
}

type SortColumn = 'sku' | 'product_name' | 'case_gross_weight_lb' | 'freight_class' | 'divergence_count' | 'annual_cost'
type SortDirection = 'asc' | 'desc'

// Column headers, also used as each cell's data-label (the stacked phone layout
// prints the label beside the value).
const COLUMN_LABELS: Record<SortColumn, string> = {
  sku: 'SKU',
  product_name: 'Product Name',
  case_gross_weight_lb: 'MoR Weight (lb)',
  freight_class: 'Freight Class',
  divergence_count: 'Divergence Count',
  annual_cost: 'Annual Cost',
}

const DRIVER_LABELS: Record<string, string> = {
  ltl_reclass: 'LTL Reclassification',
  parcel_reweigh: 'Parcel Reweigh',
  compliance_cb: 'Compliance Chargeback',
}

function getSortValue(sku: SkuSummary, column: SortColumn): string | number {
  switch (column) {
    case 'sku': return sku.sku
    case 'product_name': return sku.product_name
    case 'case_gross_weight_lb': return sku.case_gross_weight_lb
    case 'freight_class': return sku.freight_class
    case 'divergence_count': return sku.divergence_count
    case 'annual_cost': return sku.cost.total_annual_cost
  }
}

function sortSkus(skus: SkuSummary[], column: SortColumn, direction: SortDirection): SkuSummary[] {
  return [...skus].sort((a, b) => {
    const aVal = getSortValue(a, column)
    const bVal = getSortValue(b, column)
    const cmp = typeof aVal === 'string' && typeof bVal === 'string'
      ? aVal.localeCompare(bVal)
      : (aVal as number) - (bVal as number)
    return direction === 'asc' ? cmp : -cmp
  })
}

function SortArrow({ column, sortColumn, sortDirection }: { column: SortColumn; sortColumn: SortColumn; sortDirection: SortDirection }) {
  if (column !== sortColumn) return null
  return <span className="pv-sort-arrow" aria-hidden="true">{sortDirection === 'asc' ? ' ▲' : ' ▼'}</span>
}

// The sort control is a real <button> so it is focusable and operable by
// keyboard (Enter/Space) for free; aria-sort announces the current order.
function SortableHeader({
  column, label, sortColumn, sortDirection, onSort, align,
}: {
  column: SortColumn
  label: string
  sortColumn: SortColumn
  sortDirection: SortDirection
  onSort: (column: SortColumn) => void
  align?: 'right'
}) {
  const isActive = column === sortColumn
  return (
    <th
      role="columnheader"
      className={align === 'right' ? 'pv-th pv-th--right' : 'pv-th'}
      aria-sort={isActive ? (sortDirection === 'asc' ? 'ascending' : 'descending') : 'none'}
    >
      <button type="button" className="pv-th-button" onClick={() => onSort(column)}>
        {label}
        <SortArrow column={column} sortColumn={sortColumn} sortDirection={sortDirection} />
      </button>
    </th>
  )
}

export default function PortfolioView({ data, fourSystem }: PortfolioViewProps) {
  const [sortColumn, setSortColumn] = useState<SortColumn>('annual_cost')
  const [sortDirection, setSortDirection] = useState<SortDirection>('desc')
  const [expandedSku, setExpandedSku] = useState<string | null>(null)

  const handleSort = (column: SortColumn) => {
    if (column === sortColumn) {
      setSortDirection(d => d === 'asc' ? 'desc' : 'asc')
    } else {
      setSortColumn(column)
      setSortDirection('desc')
    }
  }

  const handleRowClick = (sku: string) => {
    setExpandedSku(prev => prev === sku ? null : sku)
  }

  const sorted = sortSkus(data.skus, sortColumn, sortDirection)

  return (
    <div className="pv">
      <div className="pv-kpis">
        <div className="pv-kpi-card">
          <span className="pv-kpi-value">{formatCurrency(data.aggregate.total_annual_cost)}</span>
          <span className="pv-kpi-label">Total annual cost of divergence</span>
        </div>
        <div className="pv-kpi-card">
          <span className="pv-kpi-value">{data.aggregate.skus_with_class_mismatch}</span>
          <span className="pv-kpi-label">SKUs with freight class mismatch</span>
        </div>
        <div className="pv-kpi-card">
          <span className="pv-kpi-value">{data.aggregate.total_skus}</span>
          <span className="pv-kpi-label">Total SKUs analyzed</span>
        </div>
        <div className="pv-kpi-card" data-testid="pv-four-system-counts">
          <span className="pv-kpi-value">
            {fourSystem.counts.published_differs_from_erp} of {fourSystem.counts.total_skus}
          </span>
          <span className="pv-kpi-label">Published record differs from ERP</span>
          <span className="pv-kpi-value">
            {fourSystem.counts.erp_differs_from_warehouse} of {fourSystem.counts.total_skus}
          </span>
          <span className="pv-kpi-label">ERP differs from warehouse measurement</span>
          <span className="pv-kpi-label">
            Differs: case weight or a case dimension more than {fourSystem.tolerances.weight_lb} lb
            or {fourSystem.tolerances.dimension_in} in apart.
          </span>
        </div>
      </div>

      <div className="pv-table-wrapper">
        <table className="pv-table" role="table">
          <thead role="rowgroup">
            <tr role="row">
              {([
                'sku',
                'product_name',
                'case_gross_weight_lb',
                'freight_class',
                'divergence_count',
              ] as SortColumn[]).map((column) => (
                <SortableHeader
                  key={column}
                  column={column}
                  label={COLUMN_LABELS[column]}
                  sortColumn={sortColumn}
                  sortDirection={sortDirection}
                  onSort={handleSort}
                />
              ))}
              <SortableHeader
                column="annual_cost"
                label={COLUMN_LABELS.annual_cost}
                sortColumn={sortColumn}
                sortDirection={sortDirection}
                onSort={handleSort}
                align="right"
              />
            </tr>
          </thead>
          <tbody role="rowgroup">
            {sorted.map(sku => (
              <SkuRow
                key={sku.sku}
                sku={sku}
                isExpanded={expandedSku === sku.sku}
                onToggle={() => handleRowClick(sku.sku)}
              />
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

function SkuRow({ sku, isExpanded, onToggle }: { sku: SkuSummary; isExpanded: boolean; onToggle: () => void }) {
  // Show every driver that contributes to the row total (nonzero) so the
  // expanded breakdown always reconciles to the total shown in the row. A
  // negative driver (should one ever appear) is displayed, not hidden while
  // still counting toward the total.
  const activeDrivers = Object.entries(sku.cost.drivers).filter(
    ([, d]) => d.annual_cost !== 0,
  )

  return (
    <>
      <tr
        role="row"
        className="pv-row"
        onClick={onToggle}
        onKeyDown={(e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault()
            onToggle()
          }
        }}
        tabIndex={0}
        aria-expanded={isExpanded}
        aria-label={`${sku.sku} ${sku.product_name}, cost breakdown`}
        style={{ cursor: 'pointer' }}
      >
        <td role="cell" className="pv-td">{sku.sku}</td>
        <td role="cell" className="pv-td" data-label={COLUMN_LABELS.product_name}>{sku.product_name}</td>
        <td role="cell" className="pv-td" data-label={COLUMN_LABELS.case_gross_weight_lb}>{formatWeight(sku.case_gross_weight_lb)}</td>
        <td role="cell" className="pv-td" data-label={COLUMN_LABELS.freight_class}>{formatClass(sku.freight_class)}</td>
        <td role="cell" className="pv-td" data-label={COLUMN_LABELS.divergence_count}>{sku.divergence_count}</td>
        <td role="cell" className="pv-td pv-td--right" data-label={COLUMN_LABELS.annual_cost}>{formatCurrency(sku.cost.total_annual_cost)}</td>
      </tr>
      {isExpanded && (
        <tr role="row" className="pv-expanded-row">
          <td role="cell" className="pv-expanded-cell" colSpan={6}>
            <div className="pv-expanded-panel">
              <h4 className="pv-expanded-title">Cost Drivers</h4>
              {activeDrivers.length === 0 && (
                <p className="pv-expanded-none">No active cost drivers.</p>
              )}
              {activeDrivers.map(([key, driver]) => (
                <div key={key} className="pv-driver-row">
                  <span className="pv-driver-name">{DRIVER_LABELS[key] ?? key}</span>
                  <span className="pv-driver-detail">
                    {formatCurrency(driver.per_unit_delta)}/unit &times; {formatCount(driver.annual_units)} units
                  </span>
                  <span className="pv-driver-cost">{formatCurrency(driver.annual_cost)}/yr</span>
                </div>
              ))}
            </div>
          </td>
        </tr>
      )}
    </>
  )
}
