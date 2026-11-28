# Why our crates keep their keys

A note from the yard: we learned that a crate key must outlive the crate itself,
because the buyers search the ledger by key long after the crate is gone.
