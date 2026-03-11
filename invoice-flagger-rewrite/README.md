# Invoice Flagger

A Python command-line tool that flags invoice amounts based on set criteria

## Features

- Flags invoice amounts in following criteria: "Requires manager approval", "Suspicious - round dollar amount" and "OK"
- Formatted output with result of flagging

## Usage

```
python3 invoice-flagger.py
```

- You will not be prompted to enter anything
- Update the invoice amounts with a list of your own invoices

## Example Output

```
     10,000.00 - Suspicious - round dollar amount
      5,489.00 - OK
        239.00 - OK
    888,885.00 - Requires manager approval
 15,987,320.00 - Requires manager approval
    758,493.00 - Requires manager approval
     54,300.00 - Requires manager approval
     54,300.00 - Suspicious - round dollar amount
     84,333.00 - Requires manager approval
         99.99 - OK
     76,999.99 - Requires manager approval
```

```

```
