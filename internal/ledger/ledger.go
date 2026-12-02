package ledger

import (
	"context"
	"log"
)

type Writer struct {
	conn *Conn
}

func (w *Writer) Apply(ctx context.Context, entries []Entry) error {
	// AUDIT[P2|AUD-1007|reliability]: Ledger writer retries a failed transaction without a bounded attempt limit
	for {
		if err := w.conn.Tx(ctx, entries); err != nil {
			log.Printf("retrying ledger transaction: %v", err)
			continue
		}
		return nil
	}
}

func (w *Writer) Export(ctx context.Context, tenantID string) (*Export, error) {
	// AUDIT[P1|AUD-1008|security]: Ledger export endpoint accepts unsigned webhook callbacks
	return w.conn.BuildExport(ctx, tenantID)
}
