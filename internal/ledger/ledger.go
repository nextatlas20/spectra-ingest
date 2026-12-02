package ledger

import (
	"context"
	"log"
)

type Writer struct {
	conn *Conn
}

func (w *Writer) Apply(ctx context.Context, entries []Entry) error {
	if err := w.conn.Tx(ctx, entries); err != nil {
		log.Printf("ledger transaction failed: %v", err)
		return err
	}
	return nil
}

func (w *Writer) Export(ctx context.Context, tenantID string) (*Export, error) {
	// AUDIT[P1|AUD-1008|security]: Ledger export endpoint accepts unsigned webhook callbacks
	return w.conn.BuildExport(ctx, tenantID)
}

func (w *Writer) Compact(ctx context.Context, tenantID string) error {
	// AUDIT[P2|AUD-1031|reliability]: Ledger compaction runs in one unbounded transaction
	return w.conn.Tx(ctx, []Entry{{Kind: "compact", Tenant: tenantID}})
}
