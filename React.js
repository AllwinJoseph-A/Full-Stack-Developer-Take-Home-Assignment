import React, { useState } from "react";

function InvoiceList({ invoices }) {
  const [searchTerm, setSearchTerm] = useState("");

  // FIX: Removed the redundant 'filtered' state. 
  // Deriving this directly during render prevents the one-keystroke lag.
  const filteredInvoices = invoices.filter((inv) =>
    inv.clientName.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div>
      <input
        type="text"
        placeholder="Search by client..."
        value={searchTerm}
        onChange={(e) => setSearchTerm(e.target.value)}
      />
      <ul>
        {filteredInvoices.map((inv) => (
          // FIX: Added a unique key prop to the list item. 
          // Assuming an 'id' property exists on the invoice objects based on standard schema practices.
          <li key={inv.id}>
            {inv.clientName} - ${inv.total}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default InvoiceList;