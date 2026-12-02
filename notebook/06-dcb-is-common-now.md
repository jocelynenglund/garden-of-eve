# DCB is common now, even partly in KurrentDB

Axon Server and Framework 5, EventSourcingDB, Sekiban, Occurrent and UmaDB have it, as do about 25 other libraries and tools on dcb.events. Marten (since v8), Polecat and Fisher support it per their own docs, Wolverine builds DCB models on them, and EvidentSource uses append conditions. KurrentDB 26.1 added cross-stream consistency checks: stream-based, without tag queries.
