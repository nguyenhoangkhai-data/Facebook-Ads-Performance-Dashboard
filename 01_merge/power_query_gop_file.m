// Power Query (Power BI / Excel): Get Data > Blank Query > Advanced Editor, dán đoạn này vào.
// Sửa đường dẫn ThuMuc nếu cần. Mỗi lần thêm file mới, chỉ cần bấm Refresh.
let
    ThuMuc = "G:\My Drive\Unigap\Project CLAUDE\00_Raw",
    Source = Folder.Files(ThuMuc),
    ChiExcel = Table.SelectRows(Source, each [Extension] = ".xlsx" and not Text.StartsWith([Name], "~$")),
    DocFile = Table.AddColumn(ChiExcel, "Bang", each
        Table.PromoteHeaders(Excel.Workbook([Content], null, true){0}[Data], [PromoteAllScalars = true])),
    GiuCot = Table.SelectColumns(DocFile, {"Name", "Bang"}),
    DoiTen = Table.RenameColumns(GiuCot, {{"Name", "Source file"}}),
    MoRong = Table.ExpandTableColumn(DoiTen, "Bang", Table.ColumnNames(DoiTen{0}[Bang])),
    BoCotTrong = Table.RemoveColumns(MoRong, {"col1", "col2"}, MissingField.Ignore),
    BoDongTrong = Table.SelectRows(BoCotTrong, each [Reporting starts] <> null),
    KieuDuLieu = Table.TransformColumnTypes(BoDongTrong, {
        {"Reporting starts", type date}, {"Campaign name", type text}, {"Ad Set Name", type text},
        {"Ad name", type text}, {"Objective", type text},
        {"Reach", Int64.Type}, {"Impressions", Int64.Type}, {"Frequency", type number}, {"Spent", type number},
        {"CTR (link click-through rate)", type number}, {"CPC (All) (VND)", type number},
        {"CPM (cost per 1,000 impressions) (VND)", type number}, {"Cost per 1,000 people reached (VND)", type number},
        {"Conversions", type number}, {"Conversion values", type number}, {"Cost per conversion", type number},
        {"Post comments", Int64.Type}, {"Link clicks", Int64.Type}, {"Messaging", Int64.Type}})
in
    KieuDuLieu
